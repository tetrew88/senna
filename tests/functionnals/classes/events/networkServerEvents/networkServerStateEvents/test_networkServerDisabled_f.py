"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStateEvents.networkServerDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerDisabled
    target = NetworkServerTarget()
