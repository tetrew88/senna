"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemActivated
    target = OperatingSystemTarget()
