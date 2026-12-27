"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientLifeCycleEvents.serverClientCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientCreated
    target = ServerClientTarget()
