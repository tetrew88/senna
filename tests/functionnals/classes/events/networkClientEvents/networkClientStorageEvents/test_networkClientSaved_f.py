"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStorageEvents.networkClientSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientSaved
    target = NetworkClientTarget()
