"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientLifeCycleEvents.serverClientTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientTimeToLiveUpdated
    target = ServerClientTarget()
