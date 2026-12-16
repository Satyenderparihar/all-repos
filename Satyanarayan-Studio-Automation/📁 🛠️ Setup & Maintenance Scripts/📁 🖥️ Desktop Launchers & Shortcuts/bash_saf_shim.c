#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <ctype.h>

static void urldecode(char *dst, const char *src) {
    char a, b;
    while (*src) {
        if ((*src == '%') &&
            ((a = src[1]) && (b = src[2])) &&
            (isxdigit(a) && isxdigit(b))) {
            if (a >= 'a' && a <= 'f') a -= 'a'-'A';
            if (a >= 'A' && a <= 'F') a -= ('A' - 10);
            else a -= '0';
            if (b >= 'a' && b <= 'f') b -= 'a'-'A';
            if (b >= 'A' && b <= 'F') b -= ('A' - 10);
            else b -= '0';
            *dst++ = 16*a + b;
            src += 3;
        } else if (*src == '+') {
            *dst++ = ' ';
            src++;
        } else {
            *dst++ = *src++;
        }
    }
    *dst = '\0';
}

int main(int argc, char **argv) {
    // Only intercept when Termux is invoked by Android to run a file directly
    // e.g. bash "/content:/.../RAM_BOOSTER.sh"
    if (argc >= 2 && argv[1] != NULL && strcmp(argv[1], "-c") != 0) {
        if (strstr(argv[1], "content:") || strstr(argv[1], "content%3A")) {
            char decoded[4096];
            urldecode(decoded, argv[1]);
            char *storage = strstr(decoded, "/storage/emulated/");
            if (!storage) storage = strstr(decoded, "storage/emulated/");
            if (storage) {
                char real_path[4096];
                if (*storage != '/') {
                    snprintf(real_path, sizeof(real_path), "/%s", storage);
                } else {
                    snprintf(real_path, sizeof(real_path), "%s", storage);
                }
                
                // If the file exists, execute bash.real on this file
                if (access(real_path, R_OK) == 0) {
                    char **new_argv = malloc((argc + 1) * sizeof(char *));
                    new_argv[0] = argv[0];
                    new_argv[1] = real_path;
                    for (int i = 2; i < argc; i++) {
                        new_argv[i] = argv[i];
                    }
                    new_argv[argc] = NULL;
                    execv("/data/user/0/com.termux/files/usr/bin/bash.real", new_argv);
                    perror("execv failed");
                    return 1;
                }
            }
        }
    }
    
    // Normal bash execution
    execv("/data/user/0/com.termux/files/usr/bin/bash.real", argv);
    perror("execv bash.real failed");
    return 1;
}
