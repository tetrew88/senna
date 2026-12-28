"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyMetadataEvents.secretKeyDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyDescriptionUpdated
    target = SecretKeyTarget()
