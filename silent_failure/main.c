#include <stdio.h>
#include <sys/neutrino.h>

int main(void) {
    int chid = ChannelCreate(0);
    printf("Channel created: %d\n", chid);
    return 0;
}
