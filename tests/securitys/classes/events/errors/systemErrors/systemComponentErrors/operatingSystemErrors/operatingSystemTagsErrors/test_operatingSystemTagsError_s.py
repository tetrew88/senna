"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemTagsErrors.operatingSystemTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemTagsError
    target = OperatingSystemTarget()
