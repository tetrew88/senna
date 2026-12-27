"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientLifeCycleEvents.serverClientTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientTimeToLiveUpdated
    target = ServerClientTarget()
