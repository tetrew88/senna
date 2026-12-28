"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyTagsEvents.secretKeyTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyTagAdded
    target = SecretKeyTarget()
