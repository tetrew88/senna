"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemTagsEvents.operatingSystemTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemTagsEvent
    target = OperatingSystemTarget()
