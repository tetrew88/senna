"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileMetadataEvents.secretKeyFilePathUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFilePathUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFilePathUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFilePathUpdated
    target = SecretKeyFileTarget()
