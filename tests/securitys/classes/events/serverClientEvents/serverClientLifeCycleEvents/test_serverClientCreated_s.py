"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientLifeCycleEvents.serverClientCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientCreated
    target = ServerClientTarget()
