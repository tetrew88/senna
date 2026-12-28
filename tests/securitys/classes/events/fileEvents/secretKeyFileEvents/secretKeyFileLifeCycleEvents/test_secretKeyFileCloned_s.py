"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileLifeCycleEvents.secretKeyFileCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileCloned
    target = SecretKeyFileTarget()
