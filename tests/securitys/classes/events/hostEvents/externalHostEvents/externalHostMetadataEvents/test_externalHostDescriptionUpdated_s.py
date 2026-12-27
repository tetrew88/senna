"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostMetadataEvents.externalHostDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostDescriptionUpdated
    target = ExternalHostTarget()
