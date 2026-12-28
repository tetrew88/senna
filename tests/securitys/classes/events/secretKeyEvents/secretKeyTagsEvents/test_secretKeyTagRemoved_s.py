"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyTagsEvents.secretKeyTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyTagRemoved
    target = SecretKeyTarget()
