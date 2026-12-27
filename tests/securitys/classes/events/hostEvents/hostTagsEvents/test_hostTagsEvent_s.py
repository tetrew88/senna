"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostTagsEvents.hostTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostTagsEvent
    target = HostTarget()
