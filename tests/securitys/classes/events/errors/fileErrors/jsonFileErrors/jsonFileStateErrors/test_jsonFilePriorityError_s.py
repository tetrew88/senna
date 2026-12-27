"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.jsonFilePriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFilePriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFilePriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFilePriorityError
    target = JsonFileTarget()
