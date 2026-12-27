"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemModificationDenied
    target = OperatingSystemTarget()
