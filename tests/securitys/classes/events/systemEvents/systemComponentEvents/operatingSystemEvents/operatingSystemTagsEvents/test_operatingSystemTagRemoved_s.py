"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemTagsEvents.operatingSystemTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemTagRemoved
    target = OperatingSystemTarget()
