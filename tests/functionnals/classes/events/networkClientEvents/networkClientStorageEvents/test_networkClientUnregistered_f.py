"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStorageEvents.networkClientUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientUnregistered
    target = NetworkClientTarget()
