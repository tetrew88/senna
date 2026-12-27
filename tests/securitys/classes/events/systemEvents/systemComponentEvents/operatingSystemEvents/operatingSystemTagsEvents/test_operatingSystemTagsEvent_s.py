"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemTagsEvents.operatingSystemTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemTagsEvent
    target = OperatingSystemTarget()
