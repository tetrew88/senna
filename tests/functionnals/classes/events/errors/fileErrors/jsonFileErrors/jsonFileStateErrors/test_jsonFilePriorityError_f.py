"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.jsonFilePriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFilePriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFilePriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFilePriorityError
    target = JsonFileTarget()
