"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemAttributeNotConform
    target = OperatingSystemTarget()
