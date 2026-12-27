"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerLifeCycleEvents.networkServerTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerTimeToLiveUpdated
    target = NetworkServerTarget()
