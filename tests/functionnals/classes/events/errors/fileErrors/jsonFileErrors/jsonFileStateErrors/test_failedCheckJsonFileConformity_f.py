"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.failedCheckJsonFileConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckJsonFileConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckJsonFileConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckJsonFileConformity
    target = JsonFileTarget()
