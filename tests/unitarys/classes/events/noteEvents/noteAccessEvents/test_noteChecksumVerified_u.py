"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteAccessEvents.noteChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_noteChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the NoteChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = NoteChecksumVerified
    target = NoteTarget()
    mothers = (NoteAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "noteAccessEvent",
        "event": "note checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note checksum verified event",
        "classDescription": "class contained all basic information/functinality of a note checksum verified event"
    }
