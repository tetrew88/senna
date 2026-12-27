"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStateEvents.networkServerModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerModificationDenied
    target = NetworkServerTarget()
