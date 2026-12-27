"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processTagsErrors.processTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessTagsError
    target = ProcessTarget()
