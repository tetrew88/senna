"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileTagsEvents.secretKeyFileTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileTagsEvent
    target = SecretKeyFileTarget()
