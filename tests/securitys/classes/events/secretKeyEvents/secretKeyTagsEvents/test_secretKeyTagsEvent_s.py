"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyTagsEvents.secretKeyTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyTagsEvent
    target = SecretKeyTarget()
