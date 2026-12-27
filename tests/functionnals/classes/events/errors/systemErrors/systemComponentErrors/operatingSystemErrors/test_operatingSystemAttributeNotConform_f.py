"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemAttributeNotConform
    target = OperatingSystemTarget()
