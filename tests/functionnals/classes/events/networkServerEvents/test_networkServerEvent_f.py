"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerEvent
    target = NetworkServerTarget()
