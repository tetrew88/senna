"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStateEvents.networkServerModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerModificationDenied
    target = NetworkServerTarget()
