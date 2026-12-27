"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerLifeCycleEvents.networkServerTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerTimeToLiveResetted
    target = NetworkServerTarget()
