"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStateEvents.networkClientModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientModificationDenied
    target = NetworkClientTarget()
