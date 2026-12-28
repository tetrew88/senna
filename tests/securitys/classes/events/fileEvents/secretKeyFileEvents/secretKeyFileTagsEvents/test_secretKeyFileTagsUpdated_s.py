"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileTagsEvents.secretKeyFileTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileTagsUpdated
    target = SecretKeyFileTarget()
