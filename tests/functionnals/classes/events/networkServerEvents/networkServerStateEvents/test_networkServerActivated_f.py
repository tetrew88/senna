"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStateEvents.networkServerActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerActivated
    target = NetworkServerTarget()
