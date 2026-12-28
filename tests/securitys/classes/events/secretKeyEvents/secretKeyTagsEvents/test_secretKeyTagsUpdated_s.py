"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyTagsEvents.secretKeyTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyTagsUpdated
    target = SecretKeyTarget()
