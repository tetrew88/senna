"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStateEvents.networkServerStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerStateEvent
    target = NetworkServerTarget()
