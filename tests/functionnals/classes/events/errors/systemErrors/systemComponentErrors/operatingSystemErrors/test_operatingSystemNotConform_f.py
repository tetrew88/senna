"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemNotConform
    target = OperatingSystemTarget()
