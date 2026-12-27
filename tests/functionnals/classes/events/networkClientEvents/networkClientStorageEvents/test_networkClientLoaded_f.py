"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStorageEvents.networkClientLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientLoaded
    target = NetworkClientTarget()
