"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientLifeCycleEvents.networkClientCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientCreated
    target = NetworkClientTarget()
