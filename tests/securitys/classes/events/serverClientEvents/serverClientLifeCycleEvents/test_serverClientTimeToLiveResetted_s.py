"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientLifeCycleEvents.serverClientTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientTimeToLiveResetted
    target = ServerClientTarget()
