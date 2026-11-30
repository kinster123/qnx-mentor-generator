#include <stdio.h>
#include <sys/neutrino.h>

int main(void) {
    int chid = ChannelCreate(0);
        if (chid == -1) {
        printf("ChannelCreate failed\n");
        return 1;
    }
   printf("Channel created: %d\n", chid);
    return 0;
}
