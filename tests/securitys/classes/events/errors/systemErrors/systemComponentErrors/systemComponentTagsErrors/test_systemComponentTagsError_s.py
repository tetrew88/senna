"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentTagsErrors.systemComponentTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentTagsError
    target = SystemComponentTarget()
