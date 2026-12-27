"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStateEvents.networkClientModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientModificationDenied
    target = NetworkClientTarget()
