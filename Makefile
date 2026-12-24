SUBDIR+=	modules
#SUBDIR+= 	shared-key
SUBDIR+= 	sidechannels

SUBDIR+= 	labs/spuriouslab

#SUBDIR+=	cryptoproofs


INCLUDE_MAKEFILES=makefiles
include ${INCLUDE_MAKEFILES}/subdir.mk
