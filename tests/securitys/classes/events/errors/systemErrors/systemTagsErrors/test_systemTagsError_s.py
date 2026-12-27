"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemTagsErrors.systemTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemTagsError
    target = SystemTarget()
