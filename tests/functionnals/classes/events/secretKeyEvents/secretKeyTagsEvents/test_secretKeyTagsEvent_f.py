"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyTagsEvents.secretKeyTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyTagsEvent
    target = SecretKeyTarget()
