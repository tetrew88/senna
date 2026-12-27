"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemCreated
    target = OperatingSystemTarget()
