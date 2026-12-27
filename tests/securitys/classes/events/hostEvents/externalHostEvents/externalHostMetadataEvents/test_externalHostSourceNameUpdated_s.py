"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostMetadataEvents.externalHostSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostSourceNameUpdated
    target = ExternalHostTarget()
