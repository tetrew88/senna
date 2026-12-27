"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemNotConform
    target = OperatingSystemTarget()
