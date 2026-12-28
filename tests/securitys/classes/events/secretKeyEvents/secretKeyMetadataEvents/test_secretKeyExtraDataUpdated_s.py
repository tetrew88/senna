"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyMetadataEvents.secretKeyExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyExtraDataUpdated
    target = SecretKeyTarget()
