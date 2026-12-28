"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileTagsEvents.secretKeyFileTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileTagAdded
    target = SecretKeyFileTarget()
