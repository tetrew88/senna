"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemTagsEvents.operatingSystemTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemTagAdded
    target = OperatingSystemTarget()
