SUBDIR+=	modules
#SUBDIR+= 	shared-key
SUBDIR+= 	sidechannels

SUBDIR+= 	labs

#SUBDIR+=	cryptoproofs


INCLUDE_MAKEFILES=makefiles
include ${INCLUDE_MAKEFILES}/subdir.mk
