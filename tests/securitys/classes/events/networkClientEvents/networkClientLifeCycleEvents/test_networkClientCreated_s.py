"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientLifeCycleEvents.networkClientCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientCreated
    target = NetworkClientTarget()
