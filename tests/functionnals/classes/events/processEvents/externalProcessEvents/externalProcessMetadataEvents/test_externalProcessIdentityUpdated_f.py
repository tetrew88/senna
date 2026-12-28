"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessMetadataEvents.externalProcessIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessIdentityUpdated
    target = ExternalProcessTarget()
