#include <stdio.h>
#include <sys/neutrino.h>

int main(void) {
    for (int i = 0; i < 1000; i++) {
        int chid = ChannelCreate(0);
        if (chid == -1) {
            printf("Failed at %d\n", i);
            return 1;
        }
        ChannelDestroy(chid);
    }
    printf("Done\n");
    return 0;
}
