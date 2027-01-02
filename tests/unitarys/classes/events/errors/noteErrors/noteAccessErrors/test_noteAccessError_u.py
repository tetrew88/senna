"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteAccessErrors.noteAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteAccessError
    target = NoteTarget()
    mothers = (ClassAccessError, NoteError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "noteAccessError",
        "event": "note access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of note access error",
        "classDescription": "class contained all basic information/functinality of all note access error of the core"
    }
