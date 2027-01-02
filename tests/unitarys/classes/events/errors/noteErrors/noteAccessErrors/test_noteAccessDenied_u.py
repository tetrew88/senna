"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteAccessErrors.noteAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteAccessDenied
    target = NoteTarget()
    mothers = (NoteAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "noteAccessError",
        "event": "note access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of note access denied error",
        "classDescription": "class contained all basic information/functinality of a note access denied error"
    }
