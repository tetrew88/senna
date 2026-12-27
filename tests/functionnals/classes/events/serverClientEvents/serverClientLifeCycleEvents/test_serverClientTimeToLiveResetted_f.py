"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientLifeCycleEvents.serverClientTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientTimeToLiveResetted
    target = ServerClientTarget()
