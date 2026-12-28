"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileTagsEvents.secretKeyFileTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileTagRemoved
    target = SecretKeyFileTarget()
