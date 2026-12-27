"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostTagsEvents.hostTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostTagsEvent
    target = HostTarget()
