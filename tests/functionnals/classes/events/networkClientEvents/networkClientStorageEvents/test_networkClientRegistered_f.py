"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStorageEvents.networkClientRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientRegistered
    target = NetworkClientTarget()
