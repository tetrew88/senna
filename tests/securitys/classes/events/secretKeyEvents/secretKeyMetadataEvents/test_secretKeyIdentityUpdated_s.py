"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyMetadataEvents.secretKeyIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyIdentityUpdated
    target = SecretKeyTarget()
