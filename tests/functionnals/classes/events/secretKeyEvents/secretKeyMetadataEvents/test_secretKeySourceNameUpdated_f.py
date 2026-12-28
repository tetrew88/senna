"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyMetadataEvents.secretKeySourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeySourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeySourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeySourceNameUpdated
    target = SecretKeyTarget()
