"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerAccessEvents.networkServerAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerAccessEvent
    target = NetworkServerTarget()
